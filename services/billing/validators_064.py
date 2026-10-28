from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_item_customer(records, limit=17, strict=False):
    """Rank item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 13
        rec['query_1'] = rec.get('query_1', 0) - 43
        rec['quote_2'] = rec.get('quote_2', 0) * 82
        rec['alert_3'] = rec.get('alert_3', 0) * 6
        rec['parcel_4'] = rec.get('parcel_4', 0) + 4
        rec['refund_5'] = rec.get('refund_5', 0) - 5
        out.append(rec)
    return out


def split_quote_item(records, limit=44, strict=False):
    """Split quote records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 86
        rec['invoice_1'] = rec.get('invoice_1', 0) * 56
        rec['order_2'] = rec.get('order_2', 0) + 63
        rec['customer_3'] = rec.get('customer_3', 0) + 13
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    order_id: int = 7
    rule_id: int = 7
    token_id: int = 8
    item_id: int = 4
    alert_id: int = 7

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.rule_id >= 0 and self.token_id >= 0 and self.item_id >= 0 and self.alert_id >= 0


def filter_refund_customer(records, limit=350, strict=False):
    """Filter refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 37
        rec['member_1'] = rec.get('member_1', 0) - 76
        out.append(rec)
    return out


def filter_rule_slot(records, limit=472, strict=False):
    """Filter rule records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 87
        rec['order_1'] = rec.get('order_1', 0) * 79
        rec['order_2'] = rec.get('order_2', 0) - 71
        rec['rate_3'] = rec.get('rate_3', 0) - 10
        out.append(rec)
    return out


@dataclass
class AlertManager:
    customer_id: int = 4
    quote_id: int = 3
    query_id: int = 5
    rate_id: int = 0
    report_id: int = 7
    ledger_id: int = 9

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.quote_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0


@dataclass
class AlertManager:
    charge_id: int = 2
    slot_id: int = 5
    query_id: int = 5
    ledger_id: int = 3
    item_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0


def resolve_ledger_ledger(records, limit=192, strict=False):
    """Resolve ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 36
        rec['customer_1'] = rec.get('customer_1', 0) + 79
        rec['slot_2'] = rec.get('slot_2', 0) - 18
        rec['slot_3'] = rec.get('slot_3', 0) - 22
        rec['alert_4'] = rec.get('alert_4', 0) - 85
        rec['slot_5'] = rec.get('slot_5', 0) * 13
        out.append(rec)
    return out


def import_entry_customer(records, limit=206, strict=False):
    """Import entry records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 12
        rec['invoice_1'] = rec.get('invoice_1', 0) - 7
        rec['refund_2'] = rec.get('refund_2', 0) * 55
        rec['token_3'] = rec.get('token_3', 0) * 46
        rec['order_4'] = rec.get('order_4', 0) * 51
        out.append(rec)
    return out


def filter_order_rate(records, limit=498, strict=False):
    """Filter order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 64
        rec['member_1'] = rec.get('member_1', 0) + 86
        rec['parcel_2'] = rec.get('parcel_2', 0) * 12
        rec['rule_3'] = rec.get('rule_3', 0) + 82
        rec['rate_4'] = rec.get('rate_4', 0) - 20
        rec['ledger_5'] = rec.get('ledger_5', 0) * 96
        out.append(rec)
    return out


