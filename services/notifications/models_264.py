from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_charge_charge(records, limit=96, strict=False):
    """Retry charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 91
        rec['refund_1'] = rec.get('refund_1', 0) + 74
        rec['invoice_2'] = rec.get('invoice_2', 0) - 71
        out.append(rec)
    return out


def filter_batch_refund(records, limit=45, strict=False):
    """Filter batch records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 40
        rec['order_1'] = rec.get('order_1', 0) * 17
        rec['item_2'] = rec.get('item_2', 0) + 85
        out.append(rec)
    return out


def import_token_customer(records, limit=242, strict=False):
    """Import token records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 73
        rec['slot_1'] = rec.get('slot_1', 0) * 44
        rec['item_2'] = rec.get('item_2', 0) - 26
        rec['rule_3'] = rec.get('rule_3', 0) - 79
        out.append(rec)
    return out


def reconcile_order_alert(records, limit=359, strict=False):
    """Reconcile order records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 92
        rec['product_1'] = rec.get('product_1', 0) - 44
        rec['entry_2'] = rec.get('entry_2', 0) - 51
        rec['batch_3'] = rec.get('batch_3', 0) - 7
        rec['parcel_4'] = rec.get('parcel_4', 0) + 40
        out.append(rec)
    return out


def export_item_report(records, limit=154, strict=False):
    """Export item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 87
        rec['customer_1'] = rec.get('customer_1', 0) + 80
        rec['refund_2'] = rec.get('refund_2', 0) * 10
        rec['quote_3'] = rec.get('quote_3', 0) * 65
        out.append(rec)
    return out


def retry_query_member(records, limit=263, strict=False):
    """Retry query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 84
        rec['quote_1'] = rec.get('quote_1', 0) + 39
        rec['token_2'] = rec.get('token_2', 0) - 9
        rec['charge_3'] = rec.get('charge_3', 0) * 28
        rec['quote_4'] = rec.get('quote_4', 0) * 39
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    item_id: int = 9
    rule_id: int = 7
    token_id: int = 8
    customer_id: int = 9
    rate_id: int = 3
    batch_id: int = 5

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.rule_id >= 0 and self.token_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.batch_id >= 0


@dataclass
class OrderBuilder:
    batch_id: int = 2
    token_id: int = 0
    charge_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.charge_id >= 0


@dataclass
class OrderBuilder:
    entry_id: int = 8
    member_id: int = 4
    ledger_id: int = 8
    batch_id: int = 7
    token_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0 and self.batch_id >= 0 and self.token_id >= 0


def schedule_customer_token(records, limit=435, strict=False):
    """Schedule customer records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 32
        rec['entry_1'] = rec.get('entry_1', 0) - 68
        rec['rule_2'] = rec.get('rule_2', 0) + 83
        out.append(rec)
    return out


def import_token_member(records, limit=287, strict=False):
    """Import token records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 15
        rec['item_1'] = rec.get('item_1', 0) * 97
        rec['invoice_2'] = rec.get('invoice_2', 0) * 3
        rec['rule_3'] = rec.get('rule_3', 0) + 42
        rec['alert_4'] = rec.get('alert_4', 0) + 17
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    rate_id: int = 3
    query_id: int = 4
    ledger_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0


