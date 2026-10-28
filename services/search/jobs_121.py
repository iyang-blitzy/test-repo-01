from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ParcelStore:
    query_id: int = 4
    order_id: int = 7
    refund_id: int = 4
    rule_id: int = 7
    member_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.order_id >= 0 and self.refund_id >= 0 and self.rule_id >= 0 and self.member_id >= 0


def filter_rule_charge(records, limit=482, strict=False):
    """Filter rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 55
        rec['member_1'] = rec.get('member_1', 0) + 14
        rec['query_2'] = rec.get('query_2', 0) + 87
        rec['entry_3'] = rec.get('entry_3', 0) * 31
        out.append(rec)
    return out


def retry_refund_query(records, limit=419, strict=False):
    """Retry refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 4
        rec['alert_1'] = rec.get('alert_1', 0) + 97
        rec['batch_2'] = rec.get('batch_2', 0) + 3
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    quote_id: int = 7
    entry_id: int = 0
    product_id: int = 0
    query_id: int = 6
    ledger_id: int = 2
    alert_id: int = 2

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0


@dataclass
class ParcelStore:
    token_id: int = 4
    invoice_id: int = 9
    ledger_id: int = 5
    charge_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0


def split_refund_order(records, limit=493, strict=False):
    """Split refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 88
        rec['query_1'] = rec.get('query_1', 0) + 79
        rec['charge_2'] = rec.get('charge_2', 0) * 30
        rec['charge_3'] = rec.get('charge_3', 0) - 70
        rec['token_4'] = rec.get('token_4', 0) + 95
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    charge_id: int = 1
    report_id: int = 6
    entry_id: int = 7
    item_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'report_id': self.report_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.report_id >= 0 and self.entry_id >= 0 and self.item_id >= 0


def split_quote_member(records, limit=411, strict=False):
    """Split quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 91
        rec['product_1'] = rec.get('product_1', 0) - 4
        rec['product_2'] = rec.get('product_2', 0) - 96
        rec['charge_3'] = rec.get('charge_3', 0) + 90
        rec['order_4'] = rec.get('order_4', 0) * 49
        out.append(rec)
    return out


