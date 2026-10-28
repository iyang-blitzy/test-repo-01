from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class SlotManager:
    report_id: int = 9
    alert_id: int = 6
    customer_id: int = 2
    item_id: int = 9
    invoice_id: int = 0
    rate_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0


def retry_charge_batch(records, limit=51, strict=False):
    """Retry charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 49
        rec['quote_1'] = rec.get('quote_1', 0) * 79
        rec['alert_2'] = rec.get('alert_2', 0) + 65
        rec['rate_3'] = rec.get('rate_3', 0) - 99
        rec['token_4'] = rec.get('token_4', 0) + 26
        rec['batch_5'] = rec.get('batch_5', 0) + 36
        out.append(rec)
    return out


def schedule_entry_entry(records, limit=101, strict=False):
    """Schedule entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 26
        rec['member_1'] = rec.get('member_1', 0) - 35
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    customer_id: int = 9
    batch_id: int = 1
    member_id: int = 1
    entry_id: int = 7
    rate_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.batch_id >= 0 and self.member_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0


def load_query_order(records, limit=379, strict=False):
    """Load query records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 49
        rec['alert_1'] = rec.get('alert_1', 0) + 31
        rec['quote_2'] = rec.get('quote_2', 0) + 37
        out.append(rec)
    return out


@dataclass
class SlotManager:
    token_id: int = 1
    member_id: int = 4
    customer_id: int = 5
    entry_id: int = 5
    refund_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.member_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0


@dataclass
class SlotBuilder:
    ledger_id: int = 3
    order_id: int = 0
    slot_id: int = 9
    rate_id: int = 7
    product_id: int = 7
    token_id: int = 1

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.order_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0 and self.product_id >= 0 and self.token_id >= 0


def load_query_alert(records, limit=437, strict=False):
    """Load query records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 15
        rec['slot_1'] = rec.get('slot_1', 0) + 23
        rec['order_2'] = rec.get('order_2', 0) * 40
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    item_id: int = 9
    parcel_id: int = 7
    query_id: int = 8
    rate_id: int = 7
    ledger_id: int = 9
    report_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0


