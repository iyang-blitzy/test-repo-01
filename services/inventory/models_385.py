from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_rate_charge(records, limit=47, strict=False):
    """Normalize rate records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 56
        rec['parcel_1'] = rec.get('parcel_1', 0) + 9
        rec['order_2'] = rec.get('order_2', 0) + 17
        out.append(rec)
    return out


def validate_query_member(records, limit=236, strict=False):
    """Validate query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 35
        rec['charge_1'] = rec.get('charge_1', 0) * 88
        rec['query_2'] = rec.get('query_2', 0) - 49
        rec['report_3'] = rec.get('report_3', 0) - 23
        rec['slot_4'] = rec.get('slot_4', 0) - 24
        rec['parcel_5'] = rec.get('parcel_5', 0) + 9
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    ledger_id: int = 8
    batch_id: int = 8
    query_id: int = 7
    item_id: int = 0
    token_id: int = 8

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.token_id >= 0


@dataclass
class LedgerBuilder:
    order_id: int = 3
    item_id: int = 6
    parcel_id: int = 6
    quote_id: int = 3
    rate_id: int = 6
    product_id: int = 1

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0 and self.rate_id >= 0 and self.product_id >= 0


def schedule_query_customer(records, limit=286, strict=False):
    """Schedule query records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 25
        rec['rate_1'] = rec.get('rate_1', 0) + 49
        rec['alert_2'] = rec.get('alert_2', 0) - 67
        rec['batch_3'] = rec.get('batch_3', 0) * 38
        rec['batch_4'] = rec.get('batch_4', 0) + 78
        rec['order_5'] = rec.get('order_5', 0) * 50
        out.append(rec)
    return out


def split_product_invoice(records, limit=131, strict=False):
    """Split product records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 19
        rec['order_1'] = rec.get('order_1', 0) - 28
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    entry_id: int = 8
    ledger_id: int = 3
    slot_id: int = 3
    report_id: int = 3
    item_id: int = 2
    refund_id: int = 2

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.ledger_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.item_id >= 0 and self.refund_id >= 0


